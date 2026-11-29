async def kommando_cunning(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if not self.action_object.chosen_first_card:
        if primary_player.get_number() == game_update_string[1]:
            if primary_player.get_card_given_pos(planet_pos, unit_pos).actually_a_deepstrike:
                actual_card_name = primary_player.get_card_given_pos(planet_pos, unit_pos).deepstrike_card_name
                actual_card = self.preloaded_find_card(actual_card_name)
                if actual_card.get_card_type() == "Army":
                    primary_player.deepstrike_unit(planet_pos, unit_pos, in_play_card=True)
                    primary_player.resolve_played_any_event()
                    self.action_cleanup()
                elif actual_card.get_card_type() == "Event":
                    primary_player.deepstrike_event(planet_pos, unit_pos, in_play_card=True)
                    primary_player.resolve_played_any_event()
                    self.action_cleanup()
                elif actual_card.get_card_type() == "Attachment":
                    if actual_card.planet_attachment:
                        primary_player.add_attachment_to_planet(planet_pos, actual_card)
                        primary_player.remove_card_from_play(planet_pos, unit_pos, proper_remove=False)
                        primary_player.deepstrike_attachment_extras(planet_pos)
                        primary_player.resolve_played_any_event()
                        self.action_cleanup()
                    else:
                        self.action_object.chosen_first_card = True
                        primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                        self.action_object.misc_target_unit = (planet_pos, unit_pos)
                        self.misc_target_choice = "IN_PLAY"
    else:
        og_pla, og_pos = self.action_object.misc_target_unit
        if og_pla == planet_pos:
            if self.misc_target_choice == "RESERVE":
                card = primary_player.cards_in_reserve[og_pla][og_pos]
                if player_owning_card.attach_card(card, planet_pos, unit_pos):
                    del primary_player.cards_in_reserve[og_pla][og_pos]
                    primary_player.resolve_played_any_event()
                    self.action_cleanup()
            else:
                card_name = primary_player.get_card_given_pos(og_pla, og_pos).deepstrike_card_name
                card = self.preloaded_find_card(card_name)
                if player_owning_card.attach_card(card, planet_pos, unit_pos):
                    primary_player.remove_card_from_play(og_pla, og_pos, proper_remove=False)
                    primary_player.resolve_played_any_event()
                    self.action_cleanup()

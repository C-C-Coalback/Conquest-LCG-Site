async def anrakyr_the_traveller(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.anrakyr_unit_position != -1:
        self.planet_pos_to_deploy = int(game_update_string[1])
        if self.anrakyr_deck_choice == primary_player.name_player:
            card = self.preloaded_find_card(primary_player.discard[self.anrakyr_unit_position])
        else:
            card = self.preloaded_find_card(secondary_player.discard[self.anrakyr_unit_position])
        self.card_to_deploy = card
        print("Trying to discount: ", card.get_name())
        self.discounts_applied = 0
        hand_dis = primary_player.search_hand_for_discounts(card.get_faction(), card.get_traits())
        hq_dis = primary_player.search_hq_for_discounts(card.get_faction(), card.get_traits())
        in_play_dis = primary_player.search_all_planets_for_discounts(card.get_traits(), card.get_faction())
        same_planet_dis, same_planet_auto_dis = \
            primary_player.search_same_planet_for_discounts(card.get_faction(), self.planet_pos_to_deploy)
        self.available_discounts = hq_dis + in_play_dis + same_planet_dis + hand_dis
        if self.discounts_applied >= self.available_discounts:
            added_card_to_planet = False
            own_card = True
            if self.anrakyr_deck_choice == secondary_player.name_player:
                own_card = False
            added_card_to_planet, _ = primary_player.play_card(
                chosen_planet, card=self.card_to_deploy, is_owner_of_card=own_card
            )
            if added_card_to_planet == "SUCCESS":
                self.queued_sound = "onplay"
                primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                            self.action_object.position_of_actioned_card[1])
                position_of_unit = primary_player.count_units_at_planet(chosen_planet) - 1
                primary_player.get_card_given_pos(chosen_planet, position_of_unit).\
                    valid_target_dynastic_weaponry = True
                if "Dynastic Weaponry" in primary_player.discard:
                    if not primary_player.check_if_already_have_reaction("Dynastic Weaponry"):
                        self.create_reaction("Dynastic Weaponry", primary_player.name_player,
                                             (int(primary_player.get_number()), chosen_planet, position_of_unit))
                if primary_player.optimized_protocol_check():
                    self.create_reaction("Optimized Protocol", primary_player.name_player,
                                         (int(primary_player.get_number()), chosen_planet, position_of_unit))
                self.action_cleanup()
                if self.anrakyr_deck_choice == primary_player.name_player:
                    del primary_player.discard[self.anrakyr_unit_position]
                else:
                    del secondary_player.discard[self.anrakyr_unit_position]
        else:
            self.stored_mode = self.mode
            self.mode = "DISCOUNT"
            self.planet_aiming_reticle_position = int(game_update_string[1])
            self.planet_aiming_reticle_active = True

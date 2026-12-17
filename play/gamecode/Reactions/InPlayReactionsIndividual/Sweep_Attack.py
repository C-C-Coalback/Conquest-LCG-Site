async def sweep_attack(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if reaction.chosen_first_card:
            num, origin_planet, origin_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
            if secondary_player.number == game_update_string[1]:
                if abs(origin_planet - planet_pos) == 1:
                    if reaction.misc_counter == 0:
                        card = self.preloaded_find_card(reaction.misc_player_storage)
                        if secondary_player.attach_card(card, planet_pos, unit_pos, not_own_attachment=True):
                            primary_player.deck.remove(reaction.misc_player_storage)
                            primary_player.shuffle_deck()
                            primary_player.discard_card_name_from_hand("Sweep Attack")
                            primary_player.aiming_reticle_coords_hand = None
                            self.delete_reaction()
                    elif reaction.misc_counter == 1:
                        card = self.preloaded_find_card(reaction.misc_player_storage)
                        if secondary_player.attach_card(card, planet_pos, unit_pos, not_own_attachment=True):
                            primary_player.discard.remove(reaction.misc_player_storage)
                            primary_player.shuffle_deck()
                            primary_player.aiming_reticle_coords_discard = None
                            primary_player.discard_card_name_from_hand("Sweep Attack")
                            primary_player.aiming_reticle_coords_hand = None
                            self.delete_reaction()

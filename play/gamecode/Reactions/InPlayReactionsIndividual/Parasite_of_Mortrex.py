async def parasite_of_mortrex(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if reaction.chosen_first_card:
            num, origin_planet, origin_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
            if secondary_player.number == game_update_string[1]:
                if origin_planet == planet_pos:
                    if reaction.misc_counter == 0:
                        card = self.preloaded_find_card(reaction.misc_player_storage)
                        if secondary_player.attach_card(card, planet_pos, unit_pos, not_own_attachment=True):
                            primary_player.deck.remove(reaction.misc_player_storage)
                            primary_player.shuffle_deck()
                            self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                            self.delete_reaction()
                    elif reaction.misc_counter == 1:
                        card = self.preloaded_find_card(reaction.misc_player_storage)
                        if secondary_player.attach_card(card, planet_pos, unit_pos, not_own_attachment=True):
                            primary_player.discard.remove(reaction.misc_player_storage)
                            primary_player.shuffle_deck()
                            primary_player.aiming_reticle_coords_discard = None
                            self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                            self.delete_reaction()

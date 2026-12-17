async def magus_harid(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if reaction.chosen_first_card:
            if secondary_player.number == game_update_string[1]:
                if secondary_player.get_card_given_pos(planet_pos, unit_pos).valid_target_magus_harid:
                    card = primary_player.get_card_in_hand(reaction.misc_player_storage)
                    if card is None:
                        return None
                    secondary_player.get_card_given_pos(planet_pos, unit_pos).add_attachment(
                        card, name_owner=primary_player.name_player, is_magus=True)
                    primary_player.remove_card_from_hand(reaction.misc_player_storage)
                    primary_player.draw_card()
                    primary_player.aiming_reticle_coords_hand = None
                    warlord_pla, warlord_pos = primary_player.get_location_of_warlord()
                    primary_player.set_once_per_round_used_given_pos(warlord_pla, warlord_pos, True)
                    self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                    self.delete_reaction()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " cannot target that unit.")

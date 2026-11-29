async def commander_shadowsun_hand(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if self.reactions_needing_resolving[0].chosen_first_card:
            if planet_pos == primary_player.warlord_commit_location:
                if game_update_string[1] == primary_player.number:
                    player_receiving_attachment = primary_player
                    not_own_attachment = False
                else:
                    player_receiving_attachment = secondary_player
                    not_own_attachment = True
                card = self.preloaded_find_card(primary_player.cards[self.location_hand_attachment_shadowsun])
                if player_receiving_attachment.play_attachment_card_to_in_play(
                        card, planet_pos, unit_pos, discounts=card.get_cost(),
                        not_own_attachment=not_own_attachment):
                    primary_player.remove_card_from_hand(self.location_hand_attachment_shadowsun)
                    primary_player.aiming_reticle_coords_hand = None
                    self.shadowsun_chose_hand = False
                    self.location_hand_attachment_shadowsun = -1
                    self.resolving_search_box = False
                    self.delete_reaction()
                else:
                    await self.send_update_message("Invalid target")

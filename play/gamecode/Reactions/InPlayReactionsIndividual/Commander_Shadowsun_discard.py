async def commander_shadowsun_discard(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if self.reactions_needing_resolving[0].chosen_first_card:
            if planet_pos == primary_player.warlord_commit_location:
                if game_update_string[1] == primary_player.number:
                    player_receiving_attachment = primary_player
                    own_attachment = True
                else:
                    player_receiving_attachment = secondary_player
                    own_attachment = False
                card = primary_player.get_card_in_discard(self.location_attachment_discard_shadowsun)
                not_own_attachment = not own_attachment
                if player_receiving_attachment.attach_card(card, planet_pos, unit_pos,
                                                           not_own_attachment=not_own_attachment):
                    del primary_player.discard[self.location_attachment_discard_shadowsun]
                    primary_player.aiming_reticle_coords_discard = None
                    self.location_attachment_discard_shadowsun = -1
                    self.resolving_search_box = False
                    self.delete_reaction()
                else:
                    await self.send_update_message("Invalid target")
